"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostLifeCycleErrors.failedCloneExternalHost import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCloneExternalHost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCloneExternalHost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCloneExternalHost
    target = ExternalHostTarget()
