"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processAccessErrors.failedGetProcessInformations import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedGetProcessInformations_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedGetProcessInformations

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedGetProcessInformations
    target = ProcessTarget()
