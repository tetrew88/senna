"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStorageErrors.failedRegisterExternalHost import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRegisterExternalHost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRegisterExternalHost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRegisterExternalHost
    target = ExternalHostTarget()
