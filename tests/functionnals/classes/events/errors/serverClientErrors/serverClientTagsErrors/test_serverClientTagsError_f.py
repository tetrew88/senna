"""extra import"""
import unittest

"""core imports"""
from classes.events.errors.serverClientErrors.serverClientTagsErrors.serverClientTagsError import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientTagsError_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientTagsError

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientTagsError
    target = ServerClientTarget()
