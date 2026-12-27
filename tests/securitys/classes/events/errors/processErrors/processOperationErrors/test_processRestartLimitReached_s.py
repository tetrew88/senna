"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processOperationErrors.processRestartLimitReached import *
from tests.commons.commonTargetEventTests_s import *

class Test_processRestartLimitReached_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessRestartLimitReached

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessRestartLimitReached
    target = ProcessTarget()
