"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessOperationErrors.externalProcessAlreadyRunning import *
from tests.commons.commonTargetEventTests_s import *

class Test_externalProcessAlreadyRunning_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ExternalProcessAlreadyRunning

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ExternalProcessAlreadyRunning
    target = ExternalProcessTarget()
