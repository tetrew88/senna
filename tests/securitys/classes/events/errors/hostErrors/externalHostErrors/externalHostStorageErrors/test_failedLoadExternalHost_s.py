"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStorageErrors.failedLoadExternalHost import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedLoadExternalHost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedLoadExternalHost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedLoadExternalHost
    target = ExternalHostTarget()
