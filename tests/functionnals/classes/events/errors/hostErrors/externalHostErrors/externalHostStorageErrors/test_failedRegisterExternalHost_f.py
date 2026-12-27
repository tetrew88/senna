"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStorageErrors.failedRegisterExternalHost import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRegisterExternalHost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRegisterExternalHost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRegisterExternalHost
    target = ExternalHostTarget()
