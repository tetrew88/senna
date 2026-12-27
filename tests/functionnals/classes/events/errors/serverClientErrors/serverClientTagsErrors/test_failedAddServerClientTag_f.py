"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientTagsErrors.failedAddServerClientTag import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedAddServerClientTag_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedAddServerClientTag

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedAddServerClientTag
    target = ServerClientTarget()
