"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessAccessErrors.failedGetExternalProcessInformations import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedGetExternalProcessInformations_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedGetExternalProcessInformations

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedGetExternalProcessInformations
    target = ExternalProcessTarget()
