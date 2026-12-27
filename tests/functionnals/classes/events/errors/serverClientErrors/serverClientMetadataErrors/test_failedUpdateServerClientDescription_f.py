"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientMetadataErrors.failedUpdateServerClientDescription import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateServerClientDescription_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateServerClientDescription

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateServerClientDescription
    target = ServerClientTarget()
