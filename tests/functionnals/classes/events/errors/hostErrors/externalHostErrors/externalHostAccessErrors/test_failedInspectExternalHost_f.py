"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostAccessErrors.failedInspectExternalHost import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedInspectExternalHost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedInspectExternalHost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedInspectExternalHost
    target = ExternalHostTarget()
