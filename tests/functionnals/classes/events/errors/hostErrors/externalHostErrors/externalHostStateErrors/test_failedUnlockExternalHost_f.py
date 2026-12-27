"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStateErrors.failedUnlockExternalHost import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUnlockExternalHost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUnlockExternalHost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUnlockExternalHost
    target = ExternalHostTarget()
