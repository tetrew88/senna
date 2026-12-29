"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorAttributeNotConform import *
from tests.commons.commonTargetEventTests_s import *

class Test_userMonitorAttributeNotConform_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the UserMonitorAttributeNotConform

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = UserMonitorAttributeNotConform
    target = UserMonitorTarget()
