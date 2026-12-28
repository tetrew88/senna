"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessLifeCycleErrors.failedResetExternalProcessTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedResetExternalProcessTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedResetExternalProcessTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedResetExternalProcessTimeToLive
    target = ExternalProcessTarget()
