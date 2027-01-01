"""extra import"""
import unittest

"""core imports"""
from classes.tools.notificationTools.notificationTool import *
from tests.commons.commonToolTests_s import *

class Test_notificationTool_s(CommonToolTests_s, unittest.TestCase):
    """
        security testing class of the NotificationTool

            test list:
                CommonToolTests_s
    """

    coreClass = NotificationTool

    def setUp(self):
        self.lockedTool = NotificationTool()