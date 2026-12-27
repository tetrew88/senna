"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientMetadataEvents.serverClientDescriptionUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientDescriptionUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientDescriptionUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientDescriptionUpdated
    target = ServerClientTarget()
