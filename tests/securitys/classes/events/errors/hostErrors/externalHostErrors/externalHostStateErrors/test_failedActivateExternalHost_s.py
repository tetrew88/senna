"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStateErrors.failedActivateExternalHost import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedActivateExternalHost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedActivateExternalHost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedActivateExternalHost
    target = ExternalHostTarget()
