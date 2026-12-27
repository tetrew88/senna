"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStateErrors.failedDisableExternalHost import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDisableExternalHost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDisableExternalHost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDisableExternalHost
    target = ExternalHostTarget()
