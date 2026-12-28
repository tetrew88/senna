"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessLifeCycleErrors.failedResetExternalProcessTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedResetExternalProcessTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedResetExternalProcessTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedResetExternalProcessTimeToLive
    target = ExternalProcessTarget()
