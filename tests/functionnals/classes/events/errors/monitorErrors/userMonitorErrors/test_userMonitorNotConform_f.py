"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.monitorErrors.userMonitorErrors.userMonitorNotConform import *
from tests.commons.commonTargetEventTests_f import *

class Test_userMonitorNotConform_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the UserMonitorNotConform

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = UserMonitorNotConform
    target = UserMonitorTarget()
