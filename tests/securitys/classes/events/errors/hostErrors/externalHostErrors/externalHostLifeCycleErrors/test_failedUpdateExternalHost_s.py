"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostLifeCycleErrors.failedUpdateExternalHost import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateExternalHost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateExternalHost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateExternalHost
    target = ExternalHostTarget()
