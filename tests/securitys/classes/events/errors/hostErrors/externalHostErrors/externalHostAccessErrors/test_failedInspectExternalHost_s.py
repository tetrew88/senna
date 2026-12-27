"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostAccessErrors.failedInspectExternalHost import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedInspectExternalHost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedInspectExternalHost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedInspectExternalHost
    target = ExternalHostTarget()
