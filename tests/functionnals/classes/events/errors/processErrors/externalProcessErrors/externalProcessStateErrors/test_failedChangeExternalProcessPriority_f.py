"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessStateErrors.failedChangeExternalProcessPriority import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedChangeExternalProcessPriority_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedChangeExternalProcessPriority

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedChangeExternalProcessPriority
    target = ExternalProcessTarget()
