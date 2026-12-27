"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processAccessErrors.failedGetProcessInformations import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetProcessInformations_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetProcessInformations

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetProcessInformations
    target = ProcessTarget()
