"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.notificationToolErrors.notificationToolError import *
from classes.tools.notificationTools.notificationTool import *
from tests.commons.commonTargetEventTests_s import *

class Test_notificationToolError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the NotificationToolError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = NotificationToolError
    target = ToolTarget(NotificationTool)
