"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostLifeCycleErrors.failedInitializeExternalHost import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInitializeExternalHost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInitializeExternalHost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInitializeExternalHost
    target = ExternalHostTarget()
