"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStateErrors.failedLockExternalHost import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLockExternalHost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLockExternalHost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLockExternalHost
    target = ExternalHostTarget()
