"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStorageErrors.failedSaveExternalHost import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSaveExternalHost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSaveExternalHost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSaveExternalHost
    target = ExternalHostTarget()
