"""extra import"""
import unittest

"""core imports"""
from classes.events.serverClientEvents.serverClientMetadataEvents.serverClientDescriptionUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_serverClientDescriptionUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the ServerClientDescriptionUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = ServerClientDescriptionUpdated
    target = ServerClientTarget()
