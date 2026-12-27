"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStorageErrors.failedLoadExternalHost import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLoadExternalHost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLoadExternalHost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLoadExternalHost
    target = ExternalHostTarget()
