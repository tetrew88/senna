"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessLifeCycleErrors.failedUpdateExternalProcessTimeToLive import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateExternalProcessTimeToLive_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateExternalProcessTimeToLive

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateExternalProcessTimeToLive
    target = ExternalProcessTarget()
