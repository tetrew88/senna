"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.systemErrors.systemComponentErrors.systemComponentAccessErrors.failedGetSystemComponentInformations import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetSystemComponentInformations_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetSystemComponentInformations

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetSystemComponentInformations
    target = SystemComponentTarget()
