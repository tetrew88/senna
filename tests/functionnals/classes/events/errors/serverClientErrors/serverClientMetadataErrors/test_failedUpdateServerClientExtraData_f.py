"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientMetadataErrors.failedUpdateServerClientExtraData import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateServerClientExtraData_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateServerClientExtraData

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateServerClientExtraData
    target = ServerClientTarget()
