"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStateErrors.failedUnlockExternalHost import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnlockExternalHost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnlockExternalHost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnlockExternalHost
    target = ExternalHostTarget()
