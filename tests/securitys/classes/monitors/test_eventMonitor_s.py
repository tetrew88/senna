"""extra import"""
import os
import tempfile
import threading
import unittest
from unittest import mock

"""core imports"""
from classes.monitors import eventMonitor
from classes.monitors.eventMonitor import *

SECRETS = ("jeton-secret", "192.168.1.42", "aa:bb:cc:dd:ee:ff")

class Test_eventMonitor_s(unittest.TestCase):
    """
        security testing class of the EventMonitor

            test list:
                the content of the events is never written
                two monitors which follow each other
                on_event which gives new events
                on_event which crashes
                on_event which uses the monitor
                reception during a check
                several threads at the same time
                limited memory
                saved data
                bad event of a mod
    """

    def setUp(self):
        self.monitor = EventMonitor(monitorName="events", maxRepeatedErrors=3, maxSourceEvents=20, readOnly=False)

    def test_content_never_written(self):
        with tempfile.TemporaryDirectory() as directory:
            self.monitor.logFilePath = os.path.join(directory, "events.log")
            self.monitor.untreatedErrorDelay = 0.000001
            events = []
            self.monitor.on_event = events.append

            for _ in range(20):
                self.monitor.receive_event(Error(event=SECRETS[0], subEvent=SECRETS[1], description=SECRETS[2], extraData={"password": SECRETS[0]}, sourceName="garage"))

            assert self.monitor.check() == False
            assert len(events) == 3
            texts = [LogFileTool.read_log_entries(self.monitor.logFilePath), str(self.monitor), self.monitor.to_json()]
            texts += [event.to_json() for event in events]

            for secret in SECRETS:
                for text in texts:
                    assert secret not in str(text)

    def test_two_monitors_which_follow_each_other(self):
        other = EventMonitor(monitorName="other", maxRepeatedErrors=1, maxSourceEvents=1, readOnly=False)
        self.monitor.on_event = other.receive_event
        other.on_event = self.monitor.receive_event

        for _ in range(3):
            self.monitor.receive_event(Error())

        for _ in range(10):
            self.monitor.check()
            other.check()

        assert self.monitor.monitorEventCount == 3
        assert other.monitorEventCount == 0

    def test_on_event_which_gives_new_events(self):
        # example: the alert is sent by the network, and each sending gives an event
        given = []

        def give_event(event):
            given.append(event)
            assert self.monitor.receive_event(Error(sourceName="network")) == True

        self.monitor.on_event = give_event

        for _ in range(3):
            self.monitor.receive_event(Error(sourceName="network"))

        for _ in range(20):
            self.monitor.check()

        # one alert, not one by check
        assert len(given) == 1

    def test_on_event_which_crashes(self):
        self.monitor.on_event = mock.Mock(side_effect=RuntimeError("jeton-secret"))

        for sourceName in ("garage", "garden"):
            for _ in range(3):
                self.monitor.receive_event(Error(sourceName=sourceName))

        assert self.monitor.check() == False
        assert self.monitor.monitorAlertCount == 2

    def test_on_event_which_uses_the_monitor(self):
        def use_monitor(event):
            self.monitor.watch_source("garage")
            self.monitor.reset_counts()
            self.monitor.maxRepeatedErrors = 5
            self.monitor.get_untreated_errors()

        self.monitor.on_event = use_monitor

        for _ in range(3):
            self.monitor.receive_event(Error(sourceName="garage"))

        assert self.monitor.check() == False
        assert self.monitor.maxRepeatedErrors == 5

    def test_reception_during_a_check(self):
        # another class gives an event while on_event works: it must never wait for the end of the check
        isWorking = threading.Event()
        canContinue = threading.Event()
        self.addCleanup(canContinue.set)

        def work(event):
            isWorking.set()
            canContinue.wait(30)

        self.monitor.on_event = work

        for _ in range(3):
            self.monitor.receive_event(Error())

        checkThread = threading.Thread(target=self.monitor.check, daemon=True)
        checkThread.start()
        assert isWorking.wait(30) == True
        receptionThread = threading.Thread(target=self.monitor.receive_event, args=(Event(),), daemon=True)
        receptionThread.start()
        receptionThread.join(10)
        assert receptionThread.is_alive() == False
        assert checkThread.is_alive() == True
        assert self.monitor.monitorEventCount == 4
        canContinue.set()
        checkThread.join(30)
        assert checkThread.is_alive() == False

    def test_several_threads(self):
        errors = []

        def give_events(number):
            try:
                for position in range(100):
                    assert self.monitor.receive_event(Error(sourceName=f"source {number}")) == True

                    if position % 20 == 0:
                        self.monitor.check()
                        self.monitor.get_event_counts()
            except Exception as error:
                errors.append(error)

        threads = [threading.Thread(target=give_events, args=(number,), daemon=True) for number in range(6)]

        for thread in threads:
            thread.start()

        for thread in threads:
            thread.join(60)

        assert errors == []
        assert self.monitor.monitorEventCount == self.monitor.monitorErrorCount == 600
        assert sorted(self.monitor.get_source_counts().values()) == [100] * 6

    def test_limited_memory(self):
        self.monitor.untreatedErrorDelay = 60

        with mock.patch.multiple(eventMonitor, MAX_WATCHED_EVENT_NAMES=10, MAX_UNTREATED_ERRORS=10, MAX_RECEIVED_EVENT_UUIDS=10):
            for number in range(200):
                self.monitor.receive_event(Error(sourceName=f"source {number}"))

        for kept in (self.monitor._receivedUuids, self.monitor._errorTimes, self.monitor._sourceTimes, self.monitor._waitingErrors, self.monitor._eventCounts):
            assert len(kept) <= 10

        # the known names and "others"
        assert len(self.monitor._sourceCounts) == 11
        assert sum(self.monitor.get_source_counts().values()) == 200

        for _ in range(100):
            self.monitor.receive_event(Error(sourceName="garage"))

        assert len(self.monitor._errorTimes[("Error", "garage")]["times"]) == 3
        assert len(self.monitor._sourceTimes[("", "garage")]["times"]) == 20

    def test_saved_data(self):
        # a saved monitor never contains the events, and a modified save is refused
        self.monitor.watch_source("garage")
        self.monitor.receive_event(Error(sourceName="garage"))
        data = self.monitor.to_dict()
        assert "garage" not in str(data)
        rebuilt = EventMonitor.__init_from_dict__(data)
        assert rebuilt.monitorEventCount == 0
        assert rebuilt.get_watched_sources() == {}

        for name, badValue in [("maxRepeatedErrors", 10 ** 30), ("maxSourceEvents", 10 ** 30), ("sourceEventPeriod", float("inf")), ("untreatedErrorDelay", float("nan"))]:
            with self.assertRaises(TypeError):
                EventMonitor.__init_from_dict__({**data, name: badValue})
            assert self.monitor.from_dict({**data, name: badValue}) == False

    def test_bad_event_of_a_mod(self):
        # a class which looks like an event is refused
        class FakeEvent:
            uuid = "1"
            sourceName = "garage"
            eventLevel = 3

        assert self.monitor.receive_event(FakeEvent()) == False
        assert self.monitor.monitorEventCount == 0
