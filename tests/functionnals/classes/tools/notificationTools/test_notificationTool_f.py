"""extra import"""
import unittest

"""core imports"""
from classes.tools.notificationTools.notificationTool import *
from tests.commons.commonToolTests_f import *

class Test_notificationTool_f(CommonToolTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationTool

            test list:
                CommonToolTests_f
    """

    coreClass = NotificationTool
    baseData = {"id": 1, "toolId": 5, "toolName": "NotificationTool", "toolVersion": "1.0.0", "toolConfig": {"safe": True}, "readOnly": False}