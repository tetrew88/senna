"""extra import"""
import threading
import unittest

"""core imports"""
from classes.homeAutomation.homeAutomationManagers.domicileManager import *
from classes.events.domicileEvents.domicileOperationEvents.domicileStatusChanged import DomicileStatusChanged
from tests.commons.testHelpers.testStorages import *

class Test_domicileManager_f(DomicilesTests, unittest.TestCase):
    """
        functional testing class of the DomicileManager

            heritage:
                DomicilesTests

            test list:
                domicile created, changed, then found again after a restart
                two programs change the same domicile
                new status sent to the other programs
    """

    def test_scenario_life_of_a_domicile(self):
        manager = self.create_manager()
        room = manager.get_place(self.room.placeId)
        room.placeName = "Grand salon"
        assert manager.update_place(room) == manager.set_domicile_status(self.domicileId, "holiday") == True

        # the program is started again
        newManager = DomicileManager(readOnly=False)
        assert newManager.open(self.create_storage()) == True
        domicile = newManager.get_domicile(self.domicileId)
        assert (domicile.domicileStatus, [place.placeName for place in domicile.domicilePlaces]) == ("holiday", ["Grand salon", "Jardin"])

        text = LogFileTool.read_file(manager.logFilePath)
        for line in ["domicile registered: Maison", "domicile place added: Maison: Salon", "room renamed: Grand salon: domicile: Maison", "domicile status changed: Maison"]:
            assert line in text, line

    def test_scenario_two_programs(self):
        home = self.create_manager()
        browser = DomicileManager(readOnly=False)
        assert browser.open(self.create_storage()) == True
        results = []

        def add_rooms(manager):
            for index in range(5):
                results.append(manager.add_place(self.domicileId, Room(placeName=f"Chambre {index}")))

        threads = [threading.Thread(target=add_rooms, args=(manager,)) for manager in [home, browser]]
        for thread in threads:
            thread.start()
        for thread in threads:
            thread.join()

        # no room is lost
        assert results == [True] * 10
        assert home.get_domicile(self.domicileId).domicilePlacesCount == 12

    def test_scenario_status_sent_to_the_other_programs(self):
        messages = []

        class HomeManager(DomicileManager):
            """
                example of program: it sends the new status to the other computers
            """
            def on_event(self, event):
                if isinstance(event, DomicileStatusChanged):
                    messages.append(event.to_bytes())

        manager = HomeManager(readOnly=False)
        assert manager.open(self.create_storage()) == True
        domicile = manager.create_domicile("Maison", "occupied")
        assert manager.set_domicile_status(domicile.domicileId, "night") == True

        event = DomicileStatusChanged.__init_from_bytes__(messages[0])
        assert (event.targetDomicileName, event.domicileOldValue, event.domicileNewValue) == ("Maison", "occupied", "night")