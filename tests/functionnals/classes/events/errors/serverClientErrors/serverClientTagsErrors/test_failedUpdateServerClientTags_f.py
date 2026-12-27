"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientTagsErrors.failedUpdateServerClientTags import *
from tests.commons.commonTargetEventTests_f import *

class Test_failedUpdateServerClientTags_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the FailedUpdateServerClientTags

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = FailedUpdateServerClientTags
    target = ServerClientTarget()
