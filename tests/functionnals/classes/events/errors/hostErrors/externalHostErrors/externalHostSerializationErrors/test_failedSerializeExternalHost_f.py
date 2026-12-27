"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.hostErrors.externalHostErrors.externalHostSerializationErrors.failedSerializeExternalHost import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedSerializeExternalHost_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedSerializeExternalHost

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedSerializeExternalHost
    target = ExternalHostTarget()
