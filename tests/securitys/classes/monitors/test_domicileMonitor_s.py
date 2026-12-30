"""extra import"""
import unittest

"""core imports"""
from classes.monitors.domicileMonitor import *
from tests.commons.testHelpers.testStorages import *

class Test_domicileMonitor_s(DomicilesTests, unittest.TestCase):
    """
        security testing class of the DomicileMonitor

            heritage:
                DomicilesTests

            test list:
                the monitor never changes a domicile
                domiciles never saved with the monitor
    """

    def test_security_only_reads(self):
        manager = self.create_manager()
        monitor = DomicileMonitor(readOnly=False)
        assert monitor.set_domicile_manager(manager) == True

        with open(manager._elementStorage.storagePath, "rb") as savedFile:
            content = savedFile.read()
        assert monitor.check() == True
        monitor.get_watched_domiciles()[0].domicileStatus = "night"

        with open(manager._elementStorage.storagePath, "rb") as savedFile:
            assert savedFile.read() == content
        assert manager.get_domicile(self.domicileId).domicileStatus == "occupied"

    def test_security_domiciles_never_saved(self):
        monitor = DomicileMonitor(readOnly=False)
        assert monitor.set_domicile_manager(self.create_manager()) == monitor.check() == True
        assert "Maison" not in monitor.to_json()
        assert DomicileMonitor.__init_from_json__(monitor.to_json()).domicileManager is None