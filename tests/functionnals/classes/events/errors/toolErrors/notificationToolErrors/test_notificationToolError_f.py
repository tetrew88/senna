"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.toolErrors.notificationToolErrors.notificationToolError import *
from classes.tools.notificationTools.notificationTool import *
from tests.commons.commonTargetEventTests_f import *

class Test_notificationToolError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the NotificationToolError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = NotificationToolError
    target = ToolTarget(NotificationTool)
