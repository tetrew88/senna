"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.configFileEvents.jsonConfigFileEvents.jsonConfigFileMetadataEvents.jsonConfigFileSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonConfigFileSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonConfigFileSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonConfigFileSourceNameUpdated
    target = JsonConfigFileTarget()
