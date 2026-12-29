"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorAttributeNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorAttributeNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorAttributeNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorAttributeNotConform
    target = UserMonitorTarget()
