"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientTagsErrors.failedUpdateServerClientTags import *
from tests.commons.commonTargetEventTests_s import *

class Test_failedUpdateServerClientTags_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the FailedUpdateServerClientTags

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = FailedUpdateServerClientTags
    target = ServerClientTarget()
