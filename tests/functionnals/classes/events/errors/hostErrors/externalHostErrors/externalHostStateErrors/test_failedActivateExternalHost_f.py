"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostStateErrors.failedActivateExternalHost import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedActivateExternalHost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedActivateExternalHost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedActivateExternalHost
    target = ExternalHostTarget()
