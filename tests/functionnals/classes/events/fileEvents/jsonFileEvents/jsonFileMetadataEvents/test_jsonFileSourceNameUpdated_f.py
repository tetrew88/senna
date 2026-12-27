"""extra import"""
import unittest

"""core imports"""
from classes.events.fileEvents.jsonFileEvents.jsonFileMetadataEvents.jsonFileSourceNameUpdated import *
from tests.commons.commonTargetEventTests_f import *

class Test_jsonFileSourceNameUpdated_f(CommonTargetEventTests_f, unittest.TestCase):
    """
        functional testing class of the JsonFileSourceNameUpdated

            heritage:
                CommonTargetEventTests_f
    """

    eventClass = JsonFileSourceNameUpdated
    target = JsonFileTarget()
