"""extra import"""
import unittest

"""core imports"""
from classes.graphics.elements.containers.topPanel import *
from tests.commons.commonElementTests_s import *

class Test_topPanel_s(CommonElementTests_s, unittest.TestCase):
    """
        security testing class of the TopPanel

            heritage:
                CommonElementTests_s

            test list (in addition to the inherited tests):
                a panel removed during its movement calls nobody
    """

    coreClass = TopPanel

    def test_security_removed_panel(self):
        received = []
        parent = QtTool.create_window("test", 400, 300)
        QtTool.show_widget(parent)
        self.instance.set_close_method(lambda: received.append(1))
        self.instance.create_widget(parent)
        self.instance.open_panel()
        self.instance.close_panel()
        assert self.instance.remove_widget() == True
        assert self.wait_for(lambda: received != [], 0.5) == False
        QtTool.close_widget(parent)
