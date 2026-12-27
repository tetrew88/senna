"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostLifeCycleErrors.failedUpdateExternalHost import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateExternalHost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateExternalHost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateExternalHost
    target = ExternalHostTarget()
