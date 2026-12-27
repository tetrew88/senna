"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStateErrors.failedLockExternalHost import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedLockExternalHost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedLockExternalHost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedLockExternalHost
    target = ExternalHostTarget()
