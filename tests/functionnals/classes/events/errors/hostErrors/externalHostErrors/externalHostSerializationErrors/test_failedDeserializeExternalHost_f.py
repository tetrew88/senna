"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostSerializationErrors.failedDeserializeExternalHost import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedDeserializeExternalHost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedDeserializeExternalHost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedDeserializeExternalHost
    target = ExternalHostTarget()
