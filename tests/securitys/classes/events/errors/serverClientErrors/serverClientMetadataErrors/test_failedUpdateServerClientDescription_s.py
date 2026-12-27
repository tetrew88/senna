"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientMetadataErrors.failedUpdateServerClientDescription import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateServerClientDescription_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateServerClientDescription

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateServerClientDescription
    target = ServerClientTarget()
