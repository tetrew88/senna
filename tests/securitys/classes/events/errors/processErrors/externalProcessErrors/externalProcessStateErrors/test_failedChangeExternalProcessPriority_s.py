"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStateErrors.failedChangeExternalProcessPriority import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedChangeExternalProcessPriority_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedChangeExternalProcessPriority

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedChangeExternalProcessPriority
    target = ExternalProcessTarget()
