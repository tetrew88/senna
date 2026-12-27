"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStorageErrors.failedSaveExternalHost import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSaveExternalHost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSaveExternalHost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSaveExternalHost
    target = ExternalHostTarget()
