"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostSerializationErrors.failedSerializeExternalHost import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedSerializeExternalHost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedSerializeExternalHost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedSerializeExternalHost
    target = ExternalHostTarget()
