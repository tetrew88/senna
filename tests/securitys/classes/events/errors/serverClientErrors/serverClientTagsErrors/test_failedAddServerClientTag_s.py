"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientTagsErrors.failedAddServerClientTag import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedAddServerClientTag_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedAddServerClientTag

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedAddServerClientTag
    target = ServerClientTarget()
