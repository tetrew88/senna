"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientMetadataEvents.serverClientExtraDataUpdated import *
from tests.commons.commonTargetEventTests_s import *

class Test_serverClientExtraDataUpdated_s(CommonTargetEventTests_s, unittest.TestCase):
    """
        security testing class of the ServerClientExtraDataUpdated

            heritage:
                CommonTargetEventTests_s
    """

    eventClass = ServerClientExtraDataUpdated
    target = ServerClientTarget()
