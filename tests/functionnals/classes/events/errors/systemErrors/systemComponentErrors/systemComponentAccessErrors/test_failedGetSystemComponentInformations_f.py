"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentAccessErrors.failedGetSystemComponentInformations import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedGetSystemComponentInformations_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedGetSystemComponentInformations

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedGetSystemComponentInformations
    target = SystemComponentTarget()
