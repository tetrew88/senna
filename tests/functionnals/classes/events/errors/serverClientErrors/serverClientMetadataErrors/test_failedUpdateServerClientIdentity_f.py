"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientMetadataErrors.failedUpdateServerClientIdentity import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateServerClientIdentity_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateServerClientIdentity

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateServerClientIdentity
    target = ServerClientTarget()
