"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.sennaProcessErrors.sennaProcessOperationErrors.sennaProcessAlreadyRunning import *
from tests.commons.commonTargetEventTests_s import *

class Test_sennaProcessAlreadyRunning_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the SennaProcessAlreadyRunning

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = SennaProcessAlreadyRunning
    target = SennaProcessTarget()
