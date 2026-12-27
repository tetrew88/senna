"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientTagsEvents.serverClientTagsUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientTagsUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientTagsUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientTagsUpdated
    target = ServerClientTarget()
