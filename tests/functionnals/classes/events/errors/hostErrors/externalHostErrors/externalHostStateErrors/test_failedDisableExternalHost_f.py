"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStateErrors.failedDisableExternalHost import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDisableExternalHost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDisableExternalHost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDisableExternalHost
    target = ExternalHostTarget()
