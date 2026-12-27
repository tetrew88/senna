"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientTagsErrors.serverClientTagsError import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientTagsError_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientTagsError

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientTagsError
    target = ServerClientTarget()
