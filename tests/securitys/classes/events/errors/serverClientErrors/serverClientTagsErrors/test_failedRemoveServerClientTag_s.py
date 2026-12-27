"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientTagsErrors.failedRemoveServerClientTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedRemoveServerClientTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedRemoveServerClientTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedRemoveServerClientTag
    target = ServerClientTarget()
