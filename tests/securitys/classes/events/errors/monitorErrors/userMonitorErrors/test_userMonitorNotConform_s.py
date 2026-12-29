"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorNotConform
    target = UserMonitorTarget()
