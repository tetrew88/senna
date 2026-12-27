"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientTagsErrors.failedRemoveServerClientTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedRemoveServerClientTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedRemoveServerClientTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedRemoveServerClientTag
    target = ServerClientTarget()
