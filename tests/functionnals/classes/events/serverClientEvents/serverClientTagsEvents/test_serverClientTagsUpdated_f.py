"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientTagsEvents.serverClientTagsUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientTagsUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientTagsUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientTagsUpdated
    target = ServerClientTarget()
