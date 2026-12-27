"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.processOperationErrors.processAlreadyRunning import *
from tests.commons.commonTargetEventTests_s import *

class Test_processAlreadyRunning_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ProcessAlreadyRunning

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ProcessAlreadyRunning
    target = ProcessTarget()
