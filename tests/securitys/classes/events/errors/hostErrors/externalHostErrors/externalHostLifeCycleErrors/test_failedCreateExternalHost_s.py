"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostLifeCycleErrors.failedCreateExternalHost import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedCreateExternalHost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedCreateExternalHost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedCreateExternalHost
    target = ExternalHostTarget()
