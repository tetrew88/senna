"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStorageErrors.failedUnregisterExternalHost import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUnregisterExternalHost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUnregisterExternalHost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUnregisterExternalHost
    target = ExternalHostTarget()
