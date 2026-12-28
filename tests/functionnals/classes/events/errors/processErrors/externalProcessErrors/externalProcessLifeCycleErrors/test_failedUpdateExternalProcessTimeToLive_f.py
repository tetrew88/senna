"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.processErrors.externalProcessErrors.externalProcessLifeCycleErrors.failedUpdateExternalProcessTimeToLive import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateExternalProcessTimeToLive_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateExternalProcessTimeToLive

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateExternalProcessTimeToLive
    target = ExternalProcessTarget()
