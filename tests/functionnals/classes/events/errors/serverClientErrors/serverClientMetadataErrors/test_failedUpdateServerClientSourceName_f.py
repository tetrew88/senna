"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientMetadataErrors.failedUpdateServerClientSourceName import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateServerClientSourceName_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateServerClientSourceName

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateServerClientSourceName
    target = ServerClientTarget()
