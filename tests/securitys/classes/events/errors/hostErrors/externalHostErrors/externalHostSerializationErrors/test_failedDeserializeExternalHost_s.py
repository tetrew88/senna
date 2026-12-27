"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostSerializationErrors.failedDeserializeExternalHost import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedDeserializeExternalHost_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedDeserializeExternalHost

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedDeserializeExternalHost
    target = ExternalHostTarget()
